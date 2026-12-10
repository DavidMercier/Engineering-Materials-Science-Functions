%% Copyright 2014 MERCIER David
function voigtAverage = VoigtAverage(property, volumeFraction, varargin)
%% Function giving the Voigt's average
% From "Mechanical Behavior of Materials", by Meyers M and Chawla K.,
% 2nd edition, 2008.

% author: david9684@gmail.com

if nargin < 1
    property = [10 20 30]; % in the unit of the property
end

if nargin < 2
    l_p = length(property);
    r = rand(1, l_p);
    volumeFraction = r / sum(r); % fraction in [0, 1]
end

property = property(:).';
volumeFraction = volumeFraction(:).';

if ~isnumeric(property) || ~isvector(property) || isempty(property) || any(~isfinite(property))
    error('VoigtAverage:InvalidProperty', 'property must be a non-empty finite numeric vector.');
end
if ~isnumeric(volumeFraction) || ~isvector(volumeFraction) || any(~isfinite(volumeFraction))
    error('VoigtAverage:InvalidVolumeFraction', 'volumeFraction must be a finite numeric vector.');
end
if numel(property) ~= numel(volumeFraction)
    error('VoigtAverage:SizeMismatch', 'property and volumeFraction must have the same number of elements.');
end
if any(volumeFraction < 0)
    error('VoigtAverage:NegativeVolumeFraction', 'volumeFraction entries must be >= 0.');
end
if abs(sum(volumeFraction) - 1) > 1e-10
    error('VoigtAverage:VolumeFractionSum', 'volumeFraction must sum to 1.');
end

voigtAverage = sum(volumeFraction .* property);

end